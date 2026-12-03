# DatabaseDataSourceSettings Constructor (String, String, String, Boolean)

| DatabaseDataSourceSettings Constructor (String, String, String, Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[DatabaseDataSourceSettings](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DatabaseDataSourceSettings( string provider, string connectionString, string sqlStatement, bool allowSavingCredentials )
```

##### Parameters
providerType:SystemStringThe invariant name of a .NET data source provider.connectionStringType:SystemStringThe connection string.sqlStatementType:SystemStringThe SQL statement.allowSavingCredentialsType:SystemBooleanIndicates if credentials in the connection string can saved
            in the serialized data.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DatabaseDataSourceSettings Class](T_Spotfire_Dxp_Data_Import_DatabaseDataSourceSettings.md)DatabaseDataSourceSettings Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)System.Data.CommonDbProviderFactories