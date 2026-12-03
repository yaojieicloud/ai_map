# CalculationSettingsGetSelectedRows Method

| CalculationSettingsGetSelectedRows Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the selected rows for a datatable and a[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)that has been registered together with 

            a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Not supported utility method, use DataSelection directly instead.")] protected IndexSet GetSelectedRows( CalculationDependencyIdentifier id, DataTable dt )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)to look for.dtType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for which we want the selected rows.
##### Return Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)An[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)with the selected rows.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the identifier cannot be found among the[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)identifiers. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)