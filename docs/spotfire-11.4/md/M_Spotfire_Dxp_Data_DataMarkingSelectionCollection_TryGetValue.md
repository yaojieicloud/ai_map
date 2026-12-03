# DataMarkingSelectionCollectionTryGetValue Method

| DataMarkingSelectionCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get a marking selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataMarkingSelectionCollection Class](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)