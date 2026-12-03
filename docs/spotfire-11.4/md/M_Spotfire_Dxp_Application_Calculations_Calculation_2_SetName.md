# CalculationTSettings, TResultsSetName Method

| CalculationTSettings, TResultsSetName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Set the unique (within the CalculationCollection) name of 

            this[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public override string SetName( string suggestedName )
```

##### Parameters
suggestedNameType:SystemStringThe name suggestion
##### Return Value
Type:StringIfsuggestedNameis unique it is used and returned, otherwise it is first made unique by adding (2), (3) etc.
## Remarks

---
Always use the returned value rather than thesuggestedNameto refer to the calculation
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)