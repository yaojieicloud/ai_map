# CalculationSettingsGetSelectedRows Method

| CalculationSettingsGetSelectedRows Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the selected rows for a datatable and a[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)that has been registered together with 

            a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)