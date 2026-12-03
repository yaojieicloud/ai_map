# CalculationSettingsGetColumnDependencies Method

| CalculationSettingsGetColumnDependencies Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get the column dependencies identified by a given[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected DataColumnCalculationDependencyCollection GetColumnDependencies( CalculationDependencyIdentifier id )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The id to look for
##### Return Value
Type:[DataColumnCalculationDependencyCollection](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)The[DataColumnCalculationDependencyCollection](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)that holds the columns registered withid,nullif none can be found.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)