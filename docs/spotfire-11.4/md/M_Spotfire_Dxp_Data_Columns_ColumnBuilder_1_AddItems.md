# ColumnBuilderTAddItems Method

| ColumnBuilderTAddItems Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds all elements of a[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).

            If the[ColumnBuilderT](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)is empty before this call,

            the addition can be a lot faster since in many cases the representation type

            in the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)can be directly used without doing an element by element copy.Namespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnBuilderT Class](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)