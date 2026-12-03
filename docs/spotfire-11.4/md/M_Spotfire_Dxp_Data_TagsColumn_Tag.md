# TagsColumnTag Method

| TagsColumnTag Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tag the specified rows with the given value. The row mask

            has to match current rowcount in the table and the value has to be

            part of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)