# TagsColumnRenameTagValue Method

| TagsColumnRenameTagValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Renames a tag value in the list of TagValues. The old tag

            value has to be part of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list and may

            not be the empty string. The new tag values must not be part of

            the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list and may not be the empty string.

            The new tag value cannot be longer than 150 characters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RenameTagValue( string oldValue, string newValue )
```

##### Parameters
oldValueType:SystemStringThe old tag value.newValueType:SystemStringThe new tag value.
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