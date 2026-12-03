# DataFilteringSelectionCollectionRemove Method

| DataFilteringSelectionCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Remove a filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Remove( DataFilteringSelection dataSelection )
```

##### Parameters
dataSelectionType:[Spotfire.Dxp.DataDataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)The filtering selection to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the data selection is the last one in the collection. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)