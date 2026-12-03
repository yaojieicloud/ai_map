# ColumnBuilderTAddItems Method

| ColumnBuilderTAddItems Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds all elements of a[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).

            If the[ColumnBuilderT](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)is empty before this call,

            the addition can be a lot faster since in many cases the representation type

            in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)can be directly used without doing an element by element copy.Namespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddItems( PageableList<T> items, IndexSet invalidItems )
```

##### Parameters
itemsType:[Spotfire.Dxp.Data.CollectionsPageableList](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[T](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)The list of items to addinvalidItemsType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)An[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)that has a bit set for each invalid vaule
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the parameters are null |
| InvalidOperationException | Thrown ifitems.Countis different frominvalidItems.Capacity |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnBuilderT Class](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)