# PageableListT Constructor (IEnumerableT)

| PageableListT Constructor (IEnumerableT) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)class that contains elements copied from the specified collection.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use PageableList(PageableListSettings settings, IEnumerable<T> values) instead")] public PageableList( IEnumerable<T> values )
```

##### Parameters
valuesType:System.Collections.GenericIEnumerable[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The collection whose elements are copied to the new list.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if<T>is an unsupported type |
| ArgumentNullException | Thrown ifvaluescollection isnull. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)PageableListT Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)