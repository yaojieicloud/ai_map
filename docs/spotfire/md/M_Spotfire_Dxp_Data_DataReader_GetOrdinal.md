# DataReaderGetOrdinal Method

| DataReaderGetOrdinal Method | Spotfire 15.1 API Reference |
| --- | --- |
Return the index of the named column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)