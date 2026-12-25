#pragma once

#include "CoreMinimal.h"
#include "Kismet/BlueprintFunctionLibrary.h"
#include "StageBoxProbe.generated.h"

class UBoxComponent;
class UCapsuleComponent;

// Integration sample, not compiled in UE. Keep in a project test module.
UCLASS()
class UStageBoxProbe final : public UBlueprintFunctionLibrary
{
    GENERATED_BODY()
public:
    UFUNCTION(BlueprintCallable, Category="Stage QA")
    static bool CaptureStageBoxes(const TArray<UBoxComponent*>& Boxes,
        UCapsuleComponent* PlayerBody, const FString& BuildId,
        const FString& ProfileId, FString& OutJson);
};
