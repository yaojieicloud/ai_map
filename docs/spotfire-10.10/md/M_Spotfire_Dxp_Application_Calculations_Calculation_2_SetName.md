# CalculationTSettings, TResultsSetName Method

| CalculationTSettings, TResultsSetName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Set the unique (within the CalculationCollection) name of 

            this[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)