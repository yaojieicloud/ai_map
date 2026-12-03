# DataReaderCreateReader Method (IDataReader, IListDataColumnProperties)

| DataReaderCreateReader Method (IDataReader, IListDataColumnProperties) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[DataReader](T_Spotfire_Dxp_Data_DataReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataReader CreateReader( IDataReader reader, IList<DataColumnProperties> columnProperties )
```

##### Parameters
readerType:System.DataIDataReaderThe reader.columnPropertiesType:System.Collections.GenericIList[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column properties.
##### Return Value
Type:[DataReader](T_Spotfire_Dxp_Data_DataReader.md)A newDataReaderinstance.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)