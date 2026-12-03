# DataTypeFromImportReaderColumn Method

| DataTypeFromImportReaderColumn Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Converts the type of a column, from anIDataReader, to the

            DataType used in the Data Manager.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataType FromImportReaderColumn( IDataReader reader, int columnIndex )
```

##### Parameters
readerType:System.DataIDataReaderIDataReaderto get the data type from.columnIndexType:SystemInt32Index of the column.
##### Return Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)A data type, may beUndefinedornullif thereaderwas closed.
## Remarks

---
Note that this is not always possible to correctly determine the[DataType](T_Spotfire_Dxp_Data_DataType.md)from type since

            all the date and time types share the same representation type.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)