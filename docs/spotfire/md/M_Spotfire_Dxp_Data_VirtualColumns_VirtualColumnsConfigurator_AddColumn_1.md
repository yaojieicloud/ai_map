# VirtualColumnsConfiguratorAddColumn Method (String, DataType, String, String, VirtualColumnInputIdentifier, DataColumnProperties)

| VirtualColumnsConfiguratorAddColumn Method (String, DataType, String, String, VirtualColumnInputIdentifier, DataColumnProperties) | Spotfire 15.1 API Reference |
| --- | --- |
Adds the column.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddColumn( string name, DataType dataType, string contentType, string externalId, VirtualColumnInputIdentifier inputIdentifier, DataColumnProperties properties )
```

##### Parameters
nameType:SystemStringThe name.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type.contentTypeType:SystemStringThe content type.externalIdType:SystemStringAn identifier for the column. Unlikenamethis will 

            remain constant throughout the lifetime of column and used to uniquely identify it within the producer.inputIdentifierType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The identifier for the collection of inputs for this column. This identifier

            is declared in the public new abstract class VirtualColumnInputIdentifiers that should be present in each

            VirtualColumnProducer. It is associated with an VirtualColumnInputCollection through usage of the methods

            CreateInputs, GetInputs and SetInputs on VirtualColumnProducer. The columns of the same producer can have

            the same or separate inputs and should then be given the corresponding identifiers here. Once a column is 

            associated with an input collection only values from those inputs will be present in the VirtualValueRequests 

            for values in that column.propertiesType:[Spotfire.Dxp.DataDataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)A collection of any extra properties.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifname,dataType,externalId,inputIdentifierorpropertiesare null. |
| ArgumentException | IfnameorexternalIdare the empty string. |
| InvalidOperationException | If this method is not called from ConfigureColumnsCore or the external ids are not unique within the producer. |

## Remarks

---
The first four parameters takes precedence over any set in the properties collection.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnsConfigurator Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnsConfigurator.md)AddColumn Overload[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)