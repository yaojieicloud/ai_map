# CalculationSettingsGetDataSelectionDependency Method

| CalculationSettingsGetDataSelectionDependency Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get the[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)dependency identified by a given[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected DataSelectionCalculationDependency GetDataSelectionDependency( CalculationDependencyIdentifier id )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The id to look for
##### Return Value
Type:[DataSelectionCalculationDependency](T_Spotfire_Dxp_Application_Calculations_DataSelectionCalculationDependency.md)The[DataSelectionCalculationDependency](T_Spotfire_Dxp_Application_Calculations_DataSelectionCalculationDependency.md)that holds the[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)registered 

            withid, ornullif none can be found.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)