# ListBoxFilterSetSelection Method (IEnumerableObject)

| ListBoxFilterSetSelection Method (IEnumerableObject) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Select the given values, this will remove

            all previously selected values. Note that the IncludeAllValues property needs to

            be set to false in order for this selection to affect the filtering.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetSelection( IEnumerable<Object> values )
```

##### Parameters
valuesType:System.Collections.GenericIEnumerableObjectThe values to add.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | One of the values is not of the same type as the column. |
| ArgumentNullException | One of the values or the enumerator is null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ListBoxFilter Class](T_Spotfire_Dxp_Application_Filters_ListBoxFilter.md)SetSelection Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)