# PageableListTSortS Method (PageableListS, IComparerT)

| PageableListTSortS Method (PageableListS, IComparerT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sorts a pair of[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)objects 

            (thiscontains the keys andvalueListcontains the corresponding items) 

            based on the keys inthis. The supplied comparer is used when sorting.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Sort<S>( PageableList<S> valueList, IComparer<T> comparer )
```

##### Parameters
valueListType:[Spotfire.Dxp.Data.CollectionsPageableList](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)SThe[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)that contains the values 

            that shall be sorted together with the keys inthis.comparerType:System.Collections.GenericIComparer[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The comparer to use for sorting. Ifcomparerisnull, the default comparer is used.
##### Type Parameters
SThe type of the elements of thevalueList
## Remarks

---
The sorting algoritm is an implementation of MergeSort. 

            The MergeSort algorithm is stable; that is, if two elements are equal their order is preserved.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Sort Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)