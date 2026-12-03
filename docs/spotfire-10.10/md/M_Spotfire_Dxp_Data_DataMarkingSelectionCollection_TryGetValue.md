# DataMarkingSelectionCollectionTryGetValue Method

| DataMarkingSelectionCollectionTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get a marking selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataMarkingSelectionCollection Class](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)