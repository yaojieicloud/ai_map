# DataSelectionVisualizationSubsetSelectionReference Property

| DataSelectionVisualizationSubsetSelectionReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the data selection to use. This is either a[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)or[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataSelection SelectionReference { get; set; }
```

##### Property Value
Type:[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The selection reference.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If argument is not a[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)or[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSelectionVisualizationSubset Class](T_Spotfire_Dxp_Application_Visuals_DataSelectionVisualizationSubset.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)