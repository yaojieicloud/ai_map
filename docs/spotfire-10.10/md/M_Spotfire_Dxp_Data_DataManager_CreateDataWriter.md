# DataManagerCreateDataWriter Method

| DataManagerCreateDataWriter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates the data writer given thetypeId.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataWriter CreateDataWriter( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier for the registered data

            writer.
##### Return Value
Type:[DataWriter](T_Spotfire_Dxp_Data_Export_DataWriter.md)A data writer; returns null if no data writer was found.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataManager Class](T_Spotfire_Dxp_Data_DataManager.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)