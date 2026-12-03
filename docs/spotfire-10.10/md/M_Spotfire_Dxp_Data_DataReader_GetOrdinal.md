# DataReaderGetOrdinal Method

| DataReaderGetOrdinal Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Return the index of the named column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public virtual int GetOrdinal( string columnName )
```

##### Parameters
columnNameType:SystemStringThe column name.
##### Return Value
Type:Int32The index of the named column, or-1if no such column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | columnNameisnull. |

## Remarks

---
Overrides of this method should not throw exceptions other thanArgumentNullException. In cases of error-1should be returned.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)