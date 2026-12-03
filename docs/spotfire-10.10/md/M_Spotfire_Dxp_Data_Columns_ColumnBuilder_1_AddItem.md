# ColumnBuilderTAddItem Method

| ColumnBuilderTAddItem Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new row value to the column. The row will be added

            as a new row after all previously added rows.Namespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddItem( T item )
```

##### Parameters
itemType:[T](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)The value to be stored in the row

            (should not be null, use[AddInvalidItem](M_Spotfire_Dxp_Data_Columns_ColumnBuilder_1_AddInvalidItem.md)for adding

            null and error values).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnBuilderT Class](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)