# CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, IEnumerableDataColumn)

| CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, IEnumerableDataColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a dependency on a number of[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects identified byidentifier. If a dependency with that identifier

            already exists it will replace the old dependency with the new one.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void AddDependency( CalculationDependencyIdentifier identifier, IEnumerable<DataColumn> dataColumns )
```

##### Parameters
identifierType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)used to identify and ask for the columns.dataColumnsType:System.Collections.GenericIEnumerable[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The columns to add a dependency on.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifidentifierand/ordataColumnsis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)AddDependency Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)