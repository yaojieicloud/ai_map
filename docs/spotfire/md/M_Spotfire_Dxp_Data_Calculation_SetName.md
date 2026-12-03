# CalculationSetName Method

| CalculationSetName Method | Spotfire 15.1 API Reference |
| --- | --- |
Set the unique (within the CalculationCollection) name of 

            this[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract string SetName( string suggestedName )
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)