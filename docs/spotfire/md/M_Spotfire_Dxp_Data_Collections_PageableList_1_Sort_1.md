# PageableListTSort Method (IComparerT)

| PageableListTSort Method (IComparerT) | Spotfire 15.1 API Reference |
| --- | --- |
Sorts the elements in the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)using the specified comparer.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Sort( IComparer<T> comparer )
```

##### Parameters
comparerType:System.Collections.GenericIComparer[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The comparer to use for sorting. Ifcomparerisnull, the default comparer is used.
## Remarks

---
The sorting algoritm is a combination of QuickSort and MergeSort. 

            Since QuickSort is unstable; that is, if two elements are equal their order might not be preserved, 

            the complete sort is unstable.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Sort Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)