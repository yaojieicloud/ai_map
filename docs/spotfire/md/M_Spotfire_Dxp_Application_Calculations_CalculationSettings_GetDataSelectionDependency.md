# CalculationSettingsGetDataSelectionDependency Method

| CalculationSettingsGetDataSelectionDependency Method | Spotfire 15.1 API Reference |
| --- | --- |
Get the[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)dependency identified by a given[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)