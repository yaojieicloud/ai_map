# DataManagerCreateDataWriter Method

| DataManagerCreateDataWriter Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates the data writer given thetypeId.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataManager Class](T_Spotfire_Dxp_Data_DataManager.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)