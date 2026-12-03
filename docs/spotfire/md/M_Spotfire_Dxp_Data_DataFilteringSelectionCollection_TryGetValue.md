# DataFilteringSelectionCollectionTryGetValue Method

| DataFilteringSelectionCollectionTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataFilteringSelection dataSelection )
```

##### Parameters
nameType:SystemStringThe name of the filtering selection.dataSelectionType:[Spotfire.Dxp.DataDataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)The filtering selection will be assigned

            to this parameter if it exists, null will be assigned otherwise.
##### Return Value
Type:BooleanTrue if the filtering selection was retrieved, false 

            otherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)