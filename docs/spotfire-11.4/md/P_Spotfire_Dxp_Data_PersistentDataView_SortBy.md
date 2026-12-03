# PersistentDataViewSortBy Property

| PersistentDataViewSortBy Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a list of column aliases combined with sort order to sort by. The column aliases has to match

            aliases of the ColumnExpressions in this view. The list may not be null, and is not mutable so you cannot modify

            the returned list. If no sort by configuration is provided the view will be sorted by the group by columns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IList<Tuple<string, SortOrder>> SortBy { get; set; }
```

##### Property Value
Type:IListTupleString,[SortOrder](T_Spotfire_Dxp_Data_SortOrder.md)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)