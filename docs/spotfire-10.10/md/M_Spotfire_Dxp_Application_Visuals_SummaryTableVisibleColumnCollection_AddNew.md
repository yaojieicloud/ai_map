# SummaryTableVisibleColumnCollectionAddNew Method

| SummaryTableVisibleColumnCollectionAddNew Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Add an existing data column by name.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public SummaryTableVisibleColumn AddNew( string dataColumnName )
```

##### Parameters
dataColumnNameType:SystemStringThe name of the data column.
##### Return Value
Type:[SummaryTableVisibleColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfdataColumnNamedoes not represent an existing datacolumn. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SummaryTableVisibleColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)