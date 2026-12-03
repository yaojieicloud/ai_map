# PersistentDataViewSortBy Property

| PersistentDataViewSortBy Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a list of column aliases combined with sort order to sort by. The column aliases has to match

            aliases of the ColumnExpressions in this view. The list may not be null, and is not mutable so you cannot modify

            the returned list. If no sort by configuration is provided the view will be sorted by the group by columns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)