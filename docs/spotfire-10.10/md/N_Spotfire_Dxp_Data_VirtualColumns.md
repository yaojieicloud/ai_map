# Spotfire.Dxp.Data.VirtualColumns Namespace

| Spotfire.Dxp.Data.VirtualColumns Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.VirtualColumnnamespace contains classes used for adding virtual columns.
A virtual column is a data column that only retrieves values on-demand.

The collection of VirtualColumns available to the end-user can be extended. CustomVirtualColumnProducer for the base class that needs to be implemented in order to extend the application with new functionality.

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [VirtualColumn](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn.md) | A column where the values are fetched one by one as they're needed rather than all at once. |
|   | [VirtualColumnPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumn. |
|   | [VirtualColumnAvailableInputCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnAvailableInputCollection.md) | Represents the available inputs for a virtual column producer. |
|   | [VirtualColumnAvailableInputCollectionPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnAvailableInputCollection_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumnAvailableInputCollection. |
|   | [VirtualColumnCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnCollection.md) | A collection of virtual columns. |
|   | [VirtualColumnCollectionPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnCollection_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumnProducerCollection. |
|   | [VirtualColumnInputCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputCollection.md) | Represents the inputs for one or several virtual columns. |
|   | [VirtualColumnInputCollectionPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputCollection_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumnInputCollection. |
|   | [VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md) | Used to uniquely identify the inputs of a virtual column. |
|   | [VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md) | A class which produces virtual columns. |
|   | [VirtualColumnProducerPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumnProducer. |
|   | [VirtualColumnProducerVirtualColumnInputIdentifiers](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers.md) | Implement this to contain VirtualColumnInputIdentifier objects to uniquely identify each input collection in this VirtualColumnProducer. |
|   | [VirtualColumnProducerCollection](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducerCollection.md) | A collection of virtual column producers. |
|   | [VirtualColumnProducerCollectionPropertyNames](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducerCollection_PropertyNames.md) | Contains property name constants for the public properties of VirtualColumnProducerCollection. |
|   | [VirtualColumnsConfigurator](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnsConfigurator.md) | Used to add the virtual columns to a VirtualColumnProducer. |
|   | [VirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md) | Represents the input and result for a value in a virtual column. |
|   | [VirtualValueWorkerTModel](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueWorker_1.md) | A class that serves as a worker for a VirtualColumnProducer. |
