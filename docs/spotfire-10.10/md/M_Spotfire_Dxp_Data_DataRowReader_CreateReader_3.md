# DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties, ResultProperties)

| DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties, ResultProperties) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataRowReader CreateReader( IDataReader reader, IList<DataColumnProperties> columnProperties, ResultProperties resultProperties )
```

##### Parameters
readerType:System.DataIDataReaderThe reader.columnPropertiesType:System.Collections.GenericIList[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column properties.resultPropertiesType:[Spotfire.Dxp.DataResultProperties](T_Spotfire_Dxp_Data_ResultProperties.md)The result properties.
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)A newDataRowReaderinstance.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)