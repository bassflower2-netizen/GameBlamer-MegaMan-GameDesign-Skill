#pragma once
#include <cmath>
#include <cstdint>
#include <limits>

// One instance per enemy. Game thread only. Seconds from a monotonic gameplay clock.
// No UE dependencies. The owner supplies a unique, stable enemy id within this run.
namespace PixelProtocolLab {
struct Token {
    std::uint64_t Enemy, Epoch, Serial;
    bool operator==(const Token& Other) const {
        return Enemy == Other.Enemy && Epoch == Other.Epoch && Serial == Other.Serial;
    }
};
struct Timing { double Warn, Active, Recovery; };
enum class Phase { Ready, Warning, Active, Recovery, Dead };

class AttackWindow {
    using Id = std::uint64_t;
    Token Key;
    Phase State = Phase::Ready;
    double Last = 0, Open = 0, Close = 0, End = 0;
    double LockedX = 0;
    bool Consumed = false;

    bool ValidTime(double Now) const { return std::isfinite(Now) && Now >= Last; }
public:
    explicit AttackWindow(Id Enemy, Id Epoch) : Key{Enemy, Epoch, 0} {}
    AttackWindow(const AttackWindow&) = delete;
    AttackWindow& operator=(const AttackWindow&) = delete;
    Phase GetPhase() const { return State; }
    double TargetX() const { return LockedX; }
    Token Current() const { return Key; }

    // Call once on actual visible warning onset, after the director grants a slot.
    bool Begin(Id Epoch, double Now, Timing T, double AimX, bool Visible, bool Granted) {
        if (!Key.Enemy || !Epoch || Epoch != Key.Epoch || State != Phase::Ready ||
            !Visible || !Granted || !ValidTime(Now) || !std::isfinite(AimX) ||
            Key.Serial == std::numeric_limits<Id>::max()) return false;
        const double A = Now + T.Warn, B = A + T.Active, C = B + T.Recovery;
        if (!(A > Now && B > A && C > B && std::isfinite(C))) return false;
        ++Key.Serial;
        Last = Now; Open = A; Close = B; End = C; LockedX = AimX;
        Consumed = false; State = Phase::Warning;
        return true;
    }
    // A long frame may skip the entire active window. Never deliver retroactive damage.
    // Continuous visibility is required up to and including the first active sample.
    bool Step(Token Ticket, double Now, bool Visible) {
        if (!(Ticket == Key) || !ValidTime(Now) ||
            State == Phase::Dead || State == Phase::Ready) return false;
        Last = Now;
        if (State == Phase::Warning && !Visible) {
            State = Phase::Ready;
            return true;
        }
        State = Now >= End ? Phase::Ready : Now >= Close ? Phase::Recovery :
                Now >= Open ? Phase::Active : Phase::Warning;
        return true;
    }
    // Single player, one accepted impact per attack. Check geometry, team and
    // invulnerability in the caller BEFORE claiming. Commit damage synchronously.
    bool Claim(Token Ticket, double Now, bool Eligible) {
        if (!(Ticket == Key) || State != Phase::Active || Now != Last ||
            !Eligible || Consumed) return false;
        Consumed = true;
        return true;
    }
    bool Cancel(Token Ticket) {
        if (!(Ticket == Key) || State == Phase::Dead || State == Phase::Ready) return false;
        State = Phase::Ready;
        return true;
    }
    bool Kill(Id Epoch) {
        if (Key.Epoch != Epoch || State == Phase::Dead) return false;
        State = Phase::Dead;
        return true;
    }
    bool Reset(Id NewEpoch, double Now) {
        if (NewEpoch <= Key.Epoch || !std::isfinite(Now) || Now < 0) return false;
        Key = {Key.Enemy, NewEpoch, 0};
        State = Phase::Ready; Last = Now; LockedX = 0; Consumed = false;
        return true;
    }
};
} // namespace PixelProtocolLab
