# CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, DataColumn)

| CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, DataColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a dependency on a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)identified byidentifier. If a dependency with that identifier

            already exists it will replace the old dependency with the new one.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void AddDependency( CalculationDependencyIdentifier identifier, DataColumn column )
```

##### Parameters
identifierType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)used to identify and ask for the column.columnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)to add a dependency on.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)AddDependency Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)