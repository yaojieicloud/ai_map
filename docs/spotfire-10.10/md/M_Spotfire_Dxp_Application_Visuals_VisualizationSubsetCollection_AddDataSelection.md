# VisualizationSubsetCollectionAddDataSelection Method

| VisualizationSubsetCollectionAddDataSelection Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new subset based on a data selection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataSelectionVisualizationSubset AddDataSelection( DataSelection selection )
```

##### Parameters
selectionType:[Spotfire.Dxp.DataDataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The data selection. This can be either a[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)or a[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)
##### Return Value
Type:[DataSelectionVisualizationSubset](T_Spotfire_Dxp_Application_Visuals_DataSelectionVisualizationSubset.md)The new subset.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationSubsetCollection Class](T_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)