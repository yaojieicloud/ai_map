# PageableListTSort Method (IComparerT)

| PageableListTSort Method (IComparerT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sorts the elements in the entire[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)using the specified comparer.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Sort Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)