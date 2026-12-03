# DataMarkingSelectionCollectionTryGetValue Method

| DataMarkingSelectionCollectionTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a marking selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataMarkingSelection dataSelection )
```

##### Parameters
nameType:SystemStringThe name of the marking selection.dataSelectionType:[Spotfire.Dxp.DataDataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)Assign the selection to this out

            parameter if it exists, will be set to null otherwise.
##### Return Value
Type:BooleanTrue if the marking was retrieved, false if the marking

            could not be found.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataMarkingSelectionCollection Class](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)