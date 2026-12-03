# ColumnBuilderTAddItem Method

| ColumnBuilderTAddItem Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new row value to the column. The row will be added

            as a new row after all previously added rows.Namespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnBuilderT Class](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)