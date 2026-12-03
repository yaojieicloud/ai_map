# CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, IEnumerableDataColumn)

| CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, IEnumerableDataColumn) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a dependency on a number of[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects identified byidentifier. If a dependency with that identifier

            already exists it will replace the old dependency with the new one.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)AddDependency Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)