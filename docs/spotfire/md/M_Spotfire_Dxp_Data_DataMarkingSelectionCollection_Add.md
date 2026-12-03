# DataMarkingSelectionCollectionAdd Method

| DataMarkingSelectionCollectionAdd Method | Spotfire 15.1 API Reference |
| --- | --- |
Add a new data marking selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataMarkingSelection Add( string name )
```

##### Parameters
nameType:SystemStringThe name of the new data marking selection.
##### Return Value
Type:[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)The new data marking selection.
## Remarks

---
The name of the marking selection has to be unique in all selections including

            selections in the[DataFilteringSelectionCollection](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataMarkingSelectionCollection Class](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)