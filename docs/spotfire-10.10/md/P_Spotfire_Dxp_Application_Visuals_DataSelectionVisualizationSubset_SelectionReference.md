# DataSelectionVisualizationSubsetSelectionReference Property

| DataSelectionVisualizationSubsetSelectionReference Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the data selection to use. This is either a[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)or[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSelectionVisualizationSubset Class](T_Spotfire_Dxp_Application_Visuals_DataSelectionVisualizationSubset.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)