#include "AttackWindow.h"
#include <iostream>
using namespace PixelProtocolLab;
#define CHECK(condition) do { if (!(condition)) { std::cerr << "Failed line " << __LINE__ << "\n"; return 1; } ++Checks; } while (false)
int main() {
    int Checks = 0;
    constexpr Timing T{0.5, 0.25, 0.5};
    AttackWindow A(17, 1);
    CHECK(!A.Begin(1, 0, T, 100, false, true));
    CHECK(!A.Begin(1, 0, T, 100, true, false));
    CHECK(!A.Begin(1, 0, {0, 1, 1}, 100, true, true));
    CHECK(!A.Begin(1, 0, T, NAN, true, true));
    CHECK(!A.Begin(1, 0, T, INFINITY, true, true));
    CHECK(A.Begin(1, 0, T, 100, true, true));
    auto First = A.Current();
    CHECK(!A.Begin(1, 0.2, T, 300, true, true));
    CHECK(A.TargetX() == 100);
    CHECK(A.Step(First, 0.4, true) && A.GetPhase() == Phase::Warning);
    CHECK(!A.Step(First, 0.3, true));
    CHECK(!A.Claim(First, 0.4, true));
    CHECK(A.Step(First, 0.5, true) && A.GetPhase() == Phase::Active);
    CHECK(!A.Claim(First, 0.51, true));
    CHECK(!A.Claim(First, 0.5, false));
    CHECK(A.Claim(First, 0.5, true));
    CHECK(!A.Claim(First, 0.5, true));
    CHECK(A.Step(First, 0.75, true) && A.GetPhase() == Phase::Recovery);
    CHECK(!A.Claim(First, 0.75, true));
    CHECK(A.Step(First, 1.25, true) && A.GetPhase() == Phase::Ready);
    CHECK(A.Begin(1, 2, T, -10, true, true));
    auto Second = A.Current();
    CHECK(!A.Step(First, 2.5, true));
    CHECK(!A.Cancel(First));
    CHECK(A.Step(Second, 2.5, false) && A.GetPhase() == Phase::Ready);
    CHECK(A.Begin(1, 3, T, -10, true, true));
    CHECK(A.Step(A.Current(), 4, true) && A.GetPhase() == Phase::Recovery);
    CHECK(!A.Claim(A.Current(), 4, true));
    CHECK(A.Kill(1));
    CHECK(!A.Kill(1));
    CHECK(!A.Begin(1, 5, T, 0, true, true));
    CHECK(!A.Reset(1, 0));
    CHECK(A.Reset(2, 0));
    CHECK(!A.Kill(1));
    CHECK(!A.Begin(1, 0, T, 0, true, true));
    CHECK(A.Begin(2, 0, T, 0, true, true));
    CHECK(!A.Step(First, 0.5, true));
    CHECK(!A.Step({99,2,1}, 0.5, true));
    CHECK(A.Step(A.Current(), 0.5, true));
    CHECK(A.Cancel(A.Current()));
    CHECK(!A.Claim(A.Current(), 0.5, true));
    for (int Hz : {30, 60, 120}) {
        AttackWindow Trial(1,1);
        CHECK(Trial.Begin(1, 0, T, 10, true, true));
        int Hits = 0;
        for (int Frame = 0; Frame <= Hz; ++Frame) {
            const double Now = double(Frame)/Hz;
            if (!Trial.Step(Trial.Current(), Now, true)) return 1;
            if (Trial.Claim(Trial.Current(), Now, true)) ++Hits;
        }
        CHECK(Hits == 1);
    }
    std::cout << "PASS " << Checks << " portable C++ assertions, no Unreal runtime\n";
}
