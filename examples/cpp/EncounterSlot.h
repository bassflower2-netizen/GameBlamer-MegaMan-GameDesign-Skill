#pragma once
#include <cmath>
#include <cstdint>
#include <limits>

namespace PixelProtocolLab {
// One slot per placed ordinary enemy. Kept outside the streamed actor.
// Distance to the playable viewport is nonnegative, in cm.
class EncounterSlot {
public:
    using Id = std::uint64_t;
    struct Lease { Id Slot, Attempt, Generation; };
    enum class State { Away, Requested, Present, Defeated };
private:
    const Id SlotId;
    Id AttemptId;
    Id Generation = 0;
    const int InitialHP;
    int HP;
    const double Wake, Sleep;
    State Status = State::Away;

    bool Matches(Lease L) const {
        return L.Slot == SlotId && L.Attempt == AttemptId && L.Generation == Generation;
    }
public:
    EncounterSlot(Id Slot, Id Attempt, int Health, double In, double Out)
        : SlotId(Slot), AttemptId(Attempt), InitialHP(Health), HP(Health),
          Wake(In), Sleep(Out) {}
    EncounterSlot(const EncounterSlot&) = delete;
    EncounterSlot& operator=(const EncounterSlot&) = delete;
    bool Valid() const {
        return SlotId != 0 && AttemptId != 0 && InitialHP > 0 &&
            std::isfinite(Wake) && std::isfinite(Sleep) && Wake >= 0 && Sleep > Wake;
    }
    State GetState() const { return Status; }
    int Health() const { return HP; }
    Lease Ticket() const { return {SlotId, AttemptId, Generation}; }
    bool Owns(Lease L) const { return Status == State::Present && Matches(L); }

    // True means a new async request is required. Caller observes state
    // transitions separately to tear down a retired or cancelled instance.
    bool Observe(Id Attempt, double Distance) {
        if (!Valid() || Attempt != AttemptId || !std::isfinite(Distance) ||
            Distance < 0 || Status == State::Defeated) return false;
        if (Distance >= Sleep) Status = State::Away;
        if (Distance <= Wake && Status == State::Away &&
            Generation != std::numeric_limits<Id>::max()) {
            ++Generation;
            Status = State::Requested;
            return true;
        }
        return false;
    }
    bool Complete(Lease L, bool Success) {
        if (Status != State::Requested || !Matches(L)) return false;
        Status = Success ? State::Present : State::Away;
        return true;
    }
    bool Retire(Lease L) {
        if (!Matches(L) || (Status != State::Present && Status != State::Requested)) return false;
        Status = State::Away;
        return true;
    }
    // Damage accepted by the external resolver; true only on first defeat.
    bool ApplyResolvedDamage(Lease L, int Amount) {
        if (!Owns(L) || Amount <= 0) return false;
        HP = Amount >= HP ? 0 : HP-Amount;
        if (HP != 0) return false;
        Status = State::Defeated;
        return true;
    }
    bool Restart(Id Next) {
        if (Next <= AttemptId || !Valid()) return false;
        AttemptId = Next;
        Generation = 0;
        HP = InitialHP;
        Status = State::Away;
        return true;
    }
};
}
