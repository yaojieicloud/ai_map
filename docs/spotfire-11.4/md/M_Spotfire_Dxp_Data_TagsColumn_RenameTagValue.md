# TagsColumnRenameTagValue Method

| TagsColumnRenameTagValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Renames a tag value in the list of TagValues. The old tag

            value has to be part of the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list and may

            not be the empty string. The new tag values must not be part of

            the[TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md)list and may not be the empty string.

            The new tag value cannot be longer than 150 characters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)