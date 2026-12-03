# CalculationSettingsValidateSettings Method

| CalculationSettingsValidateSettings Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Validates the suggested columns, filtering selections and marking selections with respect to the current Settings and Results. 

            In particular this means checking for circular references. This method is meant to be called from a dialog before allowing the user

            to set up dependencies that would cause errors. If the implementer forgets to do this the framework will run the same check before trying

            to calculate but without any chance for the user to modify their choices.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public CalculationSettingsValidationResult ValidateSettings( IEnumerable<DataColumn> dependentColumns, IEnumerable<DataFilteringSelection> dependentFilteringSelections, IEnumerable<DataMarkingSelection> dependentMarkingSelections )
```

##### Parameters
dependentColumnsType:System.Collections.GenericIEnumerable[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)Suggested dependencycolumnsdependentFilteringSelectionsType:System.Collections.GenericIEnumerable[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)Suggested[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md):sdependentMarkingSelectionsType:System.Collections.GenericIEnumerable[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)Suggested[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md):s
##### Return Value
Type:[CalculationSettingsValidationResult](T_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult.md)A[CalculationSettingsValidationResult](T_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult.md)object containing any errors or warnings that was the result of the check. 

            These can then be displayed to the user so they can modify their choices.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)