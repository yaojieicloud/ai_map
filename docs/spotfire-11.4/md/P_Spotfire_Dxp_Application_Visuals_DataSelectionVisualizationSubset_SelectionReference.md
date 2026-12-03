# DataSelectionVisualizationSubsetSelectionReference Property

| DataSelectionVisualizationSubsetSelectionReference Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the data selection to use. This is either a[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)or[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSelectionVisualizationSubset Class](T_Spotfire_Dxp_Application_Visuals_DataSelectionVisualizationSubset.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)