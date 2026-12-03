# ColumnBuilderTAddItem Method

| ColumnBuilderTAddItem Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new row value to the column. The row will be added

            as a new row after all previously added rows.Namespace:[Spotfire.Dxp.Data.Columns](N_Spotfire_Dxp_Data_Columns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnBuilderT Class](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[Spotfire.Dxp.Data.Columns Namespace](N_Spotfire_Dxp_Data_Columns.md)