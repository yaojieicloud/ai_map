# ListBoxFilterSetSelection Method (IEnumerableObject)

| ListBoxFilterSetSelection Method (IEnumerableObject) | Spotfire 15.1 API Reference |
| --- | --- |
Select the given values, this will remove

            all previously selected values. Note that the IncludeAllValues property needs to

            be set to false in order for this selection to affect the filtering.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ListBoxFilter Class](T_Spotfire_Dxp_Application_Filters_ListBoxFilter.md)SetSelection Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)