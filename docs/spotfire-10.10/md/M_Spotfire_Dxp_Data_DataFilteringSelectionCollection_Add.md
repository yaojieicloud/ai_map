# DataFilteringSelectionCollectionAdd Method

| DataFilteringSelectionCollectionAdd Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Add a new filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)