# PageableListT Constructor (IEnumerableT)

| PageableListT Constructor (IEnumerableT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)class that contains elements copied from the specified collection.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)PageableListT Overload[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)