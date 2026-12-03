# DatabaseDataSourceSettings Constructor (String, String, String)

| DatabaseDataSourceSettings Constructor (String, String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[DatabaseDataSourceSettings](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DatabaseDataSourceSettings( string provider, string connectionString, string sqlStatement )
```

##### Parameters
providerType:SystemStringThe invariant name of a .NET data source provider.connectionStringType:SystemStringThe connection string.sqlStatementType:SystemStringThe SQL statement.
## Remarks

---
Credentials will be removed from the connection string in the serialized data.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DatabaseDataSourceSettings Class](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)DatabaseDataSourceSettings Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)System.Data.CommonDbProviderFactories