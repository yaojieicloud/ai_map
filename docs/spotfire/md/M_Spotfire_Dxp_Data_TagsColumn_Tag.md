# TagsColumnTag Method

| TagsColumnTag Method | Spotfire 15.1 API Reference |
| --- | --- |
Tag the specified rows with the given value. The row mask

            has to match current rowcount in the table and the value has to be

            part of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Tag( string value, RowSelection rowMask )
```

##### Parameters
valueType:SystemStringThe row value. The row value has to be part

            of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list.rowMaskType:[Spotfire.Dxp.DataRowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The row mask defining the rows which

            should be tagged.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the column is not a tags column anymore. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)