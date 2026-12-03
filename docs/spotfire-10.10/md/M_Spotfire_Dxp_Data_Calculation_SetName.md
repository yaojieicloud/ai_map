# CalculationSetName Method

| CalculationSetName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Set the unique (within the CalculationCollection) name of 

            this[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)