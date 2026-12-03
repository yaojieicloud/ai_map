# DataFilteringSelectionCollectionAdd Method

| DataFilteringSelectionCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a new filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataFilteringSelection Add( string name )
```

##### Parameters
nameType:SystemStringThe name of the new filtering selection.
##### Return Value
Type:[DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)The newly created filtering selection.
## Remarks

---
The name of the marking selection has to be unique in all selections including

            selections in the[DataMarkingSelectionCollection](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)