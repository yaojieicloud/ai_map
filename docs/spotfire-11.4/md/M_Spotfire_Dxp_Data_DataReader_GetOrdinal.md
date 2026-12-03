# DataReaderGetOrdinal Method

| DataReaderGetOrdinal Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Return the index of the named column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)