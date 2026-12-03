# DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties)

| DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataRowReader CreateReader( IDataReader reader, IList<DataColumnProperties> columnProperties )
```

##### Parameters
readerType:System.DataIDataReaderThe reader.columnPropertiesType:System.Collections.GenericIList[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column properties.
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)A newDataRowReaderinstance.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)