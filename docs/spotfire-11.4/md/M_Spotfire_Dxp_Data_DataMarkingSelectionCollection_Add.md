# DataMarkingSelectionCollectionAdd Method

| DataMarkingSelectionCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a new data marking selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataMarkingSelectionCollection Class](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)