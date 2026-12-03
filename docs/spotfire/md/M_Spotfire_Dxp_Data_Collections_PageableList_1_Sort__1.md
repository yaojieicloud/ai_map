# PageableListTSortS Method (PageableListS)

| PageableListTSortS Method (PageableListS) | Spotfire 15.1 API Reference |
| --- | --- |
Sorts a pair of[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)objects 

            (thiscontains the keys andvalueListcontains the corresponding items) 

            based on the keys inthis. The default comparer is used when sorting.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Sort<S>( PageableList<S> valueList )
```

##### Parameters
valueListType:[Spotfire.Dxp.Data.CollectionsPageableList](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)SThe[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)that contains the values 

            that shall be sorted together with the keys inthis.
##### Type Parameters
SThe type of the elements of thevalueList
## Remarks

---
The sorting algoritm is an implementation of MergeSort. 

            The MergeSort algorithm is stable; that is, if two elements are equal their order is preserved.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Sort Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)