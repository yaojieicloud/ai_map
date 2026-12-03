# PersistentDataViewSortBy Property

| PersistentDataViewSortBy Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a list of column aliases combined with sort order to sort by. The column aliases has to match

            aliases of the ColumnExpressions in this view. The list may not be null, and is not mutable so you cannot modify

            the returned list. If no sort by configuration is provided the view will be sorted by the group by columns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)