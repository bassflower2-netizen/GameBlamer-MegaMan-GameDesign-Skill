#include "StageBoxProbe.h"
#include "Components/BoxComponent.h"
#include "Components/PrimitiveComponent.h"
#include "Components/CapsuleComponent.h"
#include "Dom/JsonObject.h"
#include "Dom/JsonValue.h"
#include "Engine/World.h"
#include "GameFramework/Actor.h"
#include "Serialization/JsonSerializer.h"
#include "Serialization/JsonWriter.h"
#include "Policies/CondensedJsonPrintPolicy.h"

namespace
{
    TArray<TSharedPtr<FJsonValue>> ToNumbers(const FVector& V)
    {
        TArray<TSharedPtr<FJsonValue>> Values;
        for (const double N : {V.X, V.Y, V.Z})
        {
            Values.Add(MakeShared<FJsonValueNumber>(N));
        }
        return Values;
    }

    bool SupportsQueries(const UPrimitiveComponent* Component)
    {
        const auto Mode = Component->GetCollisionEnabled();
        // Deliberately narrow development profile. Other modes require review.
        return Mode == ECollisionEnabled::QueryOnly ||
               Mode == ECollisionEnabled::QueryAndPhysics;
    }
}

bool UStageBoxProbe::CaptureStageBoxes(const TArray<UBoxComponent*>& Boxes,
    UCapsuleComponent* PlayerBody, const FString& BuildId,
    const FString& ProfileId, FString& OutJson)
{
    OutJson.Reset();
#if UE_BUILD_SHIPPING
    return false;
#else
    if (!IsInGameThread() || Boxes.IsEmpty() || !IsValid(PlayerBody) ||
        !PlayerBody->IsRegistered() || !IsValid(PlayerBody->GetOwner()) ||
        !PlayerBody->GetWorld() || BuildId.IsEmpty() || ProfileId.IsEmpty()) return false;
    const auto Root = MakeShared<FJsonObject>();
    Root->SetNumberField(TEXT("schema"), 1);
    Root->SetStringField(TEXT("source"), TEXT("declared_runtime"));
    Root->SetStringField(TEXT("map"), PlayerBody->GetWorld()->GetMapName());
    Root->SetStringField(TEXT("build_id"), BuildId);
    Root->SetStringField(TEXT("profile"), ProfileId);
    Root->SetNumberField(TEXT("radius"), PlayerBody->GetScaledCapsuleRadius());
    Root->SetNumberField(TEXT("height"), 2.0 * PlayerBody->GetScaledCapsuleHalfHeight());
    Root->SetNumberField(TEXT("plane_y"), PlayerBody->GetComponentLocation().Y);
    Root->SetBoolField(TEXT("upright"), PlayerBody->GetUpVector().Equals(FVector::UpVector, 1.e-6));
    Root->SetBoolField(TEXT("player_query"), SupportsQueries(PlayerBody) &&
        PlayerBody->GetOwner()->GetActorEnableCollision());
    TSet<FString> Seen;
    TArray<TSharedPtr<FJsonValue>> Rows;
    for (UBoxComponent* Box : Boxes)
    {
        if (!IsValid(Box) || !Box->IsRegistered() || !IsValid(Box->GetOwner()) ||
            Box->GetWorld() != PlayerBody->GetWorld()) return false;
        FString Id;
        int32 Matches = 0;
        for (const FName& Tag : Box->ComponentTags)
        {
            const FString Value = Tag.ToString();
            if (Value.StartsWith(TEXT("StageID="), ESearchCase::CaseSensitive))
            {
                Id = Value.Mid(8);
                ++Matches;
            }
        }
        if (Matches != 1 || Id.IsEmpty() || Seen.Contains(Id)) return false;
        Seen.Add(Id);
        const auto Row = MakeShared<FJsonObject>();
        Row->SetStringField(TEXT("id"), Id);
        Row->SetStringField(TEXT("component"), Box->GetPathName());
        Row->SetArrayField(TEXT("center"), ToNumbers(Box->GetComponentLocation()));
        Row->SetArrayField(TEXT("half"), ToNumbers(Box->GetScaledBoxExtent().GetAbs()));
        Row->SetBoolField(TEXT("unrotated"), Box->GetComponentQuat().Equals(FQuat::Identity, 1.e-7));
        Row->SetBoolField(TEXT("stationary"), Box->Mobility == EComponentMobility::Static);
        Row->SetBoolField(TEXT("query"), SupportsQueries(Box) && Box->GetOwner()->GetActorEnableCollision());
        Row->SetBoolField(TEXT("blocks_player"),
            Box->GetCollisionResponseToChannel(PlayerBody->GetCollisionObjectType()) == ECR_Block);
        Row->SetBoolField(TEXT("player_blocks"),
            PlayerBody->GetCollisionResponseToChannel(Box->GetCollisionObjectType()) == ECR_Block);
        Rows.Add(MakeShared<FJsonValueObject>(Row));
    }
    Root->SetArrayField(TEXT("boxes"), Rows);
    auto Writer = TJsonWriterFactory<TCHAR, TCondensedJsonPrintPolicy<TCHAR>>::Create(&OutJson);
    return FJsonSerializer::Serialize(Root, Writer);
#endif
}
