# TagsColumnTag Method

| TagsColumnTag Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tag the specified rows with the given value. The row mask

            has to match current rowcount in the table and the value has to be

            part of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)