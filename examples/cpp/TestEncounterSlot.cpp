#include "EncounterSlot.h"
#include "AttackWindow.h"
#include <iostream>

using namespace PixelProtocolLab;
#define CHECK(expr) do { if (!(expr)) { std::cerr << "Failed line " << __LINE__ << "\n"; return 1; } ++Count; } while (false)

int main() {
    int Count = 0;
    using State = EncounterSlot::State;
    EncounterSlot S(11,1,6,100,170);
    CHECK(S.Valid());
    CHECK(!EncounterSlot(0,1,6,100,170).Valid());
    CHECK(!EncounterSlot(1,1,6,100,100).Valid());
    CHECK(!S.Observe(1,NAN));
    CHECK(!S.Observe(1,101));
    CHECK(S.Observe(1,100));
    auto Old = S.Ticket();
    CHECK(!S.Observe(1,130));
    CHECK(!S.Observe(1,170));
    CHECK(S.GetState() == State::Away);
    CHECK(!S.Complete(Old,true));
    CHECK(S.Observe(1,90));
    auto Failed = S.Ticket();
    CHECK(!S.Complete(Old,true));
    CHECK(S.Complete(Failed,false));
    CHECK(S.GetState()==State::Away);
    CHECK(S.Observe(1,20));
    auto First=S.Ticket();
    CHECK(S.Complete(First,true));
    CHECK(!S.Complete(First,true));
    CHECK(!S.Owns({99,1,First.Generation}));
    CHECK(!S.ApplyResolvedDamage(First,2));
    CHECK(S.Health()==4);
    for (int I=0; I<100; ++I) {
        if (S.Observe(1,I%2 ? 99 : 160) || !S.Owns(First)) return 1;
    }
    CHECK(S.Health()==4);
    AttackWindow A(11,1);
    CHECK(A.Begin(1,0,{0.4,0.2,0.3},100,true,true));
    auto Shot=A.Current();
    CHECK(S.Retire(First));
    CHECK(!S.Retire(First));
    CHECK(S.Observe(1,0));
    auto Second=S.Ticket();
    CHECK(S.Complete(Second,true));
    CHECK(S.Health()==4);
    CHECK(!S.Retire(First));
    // Simulate an old callback whose attack-local serial still looks current.
    CHECK(A.Step(Shot,0.4,true));
    CHECK(!(S.Owns(First) && A.Claim(Shot,0.4,true)));
    CHECK(!S.ApplyResolvedDamage(First,100));
    CHECK(S.Health()==4);
    CHECK(S.ApplyResolvedDamage(Second,100));
    CHECK(!S.ApplyResolvedDamage(Second,100));
    CHECK(!S.Retire(Second));
    CHECK(!S.Observe(1,200));
    CHECK(!S.Observe(1,50));
    CHECK(S.GetState()==State::Defeated);
    CHECK(!S.Restart(1));
    CHECK(S.Restart(2));
    CHECK(S.Health()==6);
    CHECK(!S.Observe(1,0));
    CHECK(S.Observe(2,0));
    CHECK(!S.Complete(Old,true));
    CHECK(S.Complete(S.Ticket(),true));
    CHECK(!S.ApplyResolvedDamage(Second,6));
    CHECK(S.Health()==6);
    std::cout << "PASS " << Count << " slot assertions, no Unreal runtime\n";
}
