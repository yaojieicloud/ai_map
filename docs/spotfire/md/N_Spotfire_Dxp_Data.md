# Spotfire.Dxp.Data Namespace

| Spotfire.Dxp.Data Namespace | Spotfire 15.1 API Reference |
| --- | --- |
TheSpotfire.Dxp.Datanamespace contains classes for accessing, transforming and exporting data.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md) | This class describes the settings used when performing the AddColumns(DataSource, AddColumnsSettings) operation on a DataTable. |
|   | [AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md) | This class describes the settings used when performing the AddRows(DataSource, AddRowsSettings) operation on a DataTable. |
|   | [BaseMap](T_Spotfire_Dxp_Data_BaseMap.md) | Maps row indexes between a base view and a derived view. A base view is typically a DataTable and a derived view is a DataView. |
|   | [BinaryLargeObject](T_Spotfire_Dxp_Data_BinaryLargeObject.md) | Represents a value of datatype Binary. The inner representation of the data is not accessible directly, instead a BinaryLargeObject is created from a byte stream and the data is retrieved through a byte stream. |
|   | [CalculatedColumn](T_Spotfire_Dxp_Data_CalculatedColumn.md) | An instance of this class can be retrieved from a DataColumn using the AsT method when the column type of the DataColumn is Calculated. This class is used for modifying the calculated column. |
|   | [Calculation](T_Spotfire_Dxp_Data_Calculation.md) | Abstract class representing a calculation. |
|   | [CalculationPropertyNames](T_Spotfire_Dxp_Data_Calculation_PropertyNames.md) | Contains property name constants for the public properties of Calculation. |
|   | [ColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md) | This class describes an equality relation between two columns in different tables. A relation like '[Tbl1].[Column1] = Upper([Tbl2].[Column1])' is defined using two expressions '[Tbl1].[Column1]' and 'Upper([Tbl2].[Column1])'. These expressions are evaluated in the different source tables, so if one of the tables are external then you can use the methods provided by that external data source and if the table is not external then you can use the standard Spotfire expression language functions. Additionally you can also provide left and right transform expressions which are evaluated on top of the left/right expressions supporting all standard Spotfire expression language functions. These expression refer to the result of the corresponding expression using the name ValueColumnName. For example you need to perform "Upper" on Tbl2 but the external system doesn't support that method you can define left and right expressions like '[Tbl1].[Column1]' and '[Tbl2].[Column1]' but add additional transform expressions like '[Value]' and 'Upper([Value])'. |
|   | [ColumnRelationCollection](T_Spotfire_Dxp_Data_ColumnRelationCollection.md) | A collection of ColumnRelation objects. |
|   | [ColumnRelationCollectionPropertyNames](T_Spotfire_Dxp_Data_ColumnRelationCollection_PropertyNames.md) | The property names for ColumnRelationCollection. |
|   | [ColumnsChangedResult](T_Spotfire_Dxp_Data_ColumnsChangedResult.md) | This is a report on the changes in a DataTable after a large operation such as ReplaceData(DataSource) is performed. It should be used to notify the user of the changes. |
|   | [DataColumn](T_Spotfire_Dxp_Data_DataColumn.md) | This is a data column which is part of a data table and can be used to retrieve data on row values, hierarchies and properties. The data column implements the IDataColumn which is to be used for non-modification operations on the data column. This class has no public constructors, see the DataColumnCollection class for methods which create data columns. |
|   | [DataColumnPropertyNames](T_Spotfire_Dxp_Data_DataColumn_PropertyNames.md) | Contains property name constants for the public properties of DataColumn. |
|   | [DataColumnCollection](T_Spotfire_Dxp_Data_DataColumnCollection.md) | This is a collection of DataColumn columns in a DataTable. This class is used to retrieve columns and to add new columns. |
|   | [DataColumnCollectionPropertyNames](T_Spotfire_Dxp_Data_DataColumnCollection_PropertyNames.md) | Contains property name constants for the public properties of DataColumnCollection. |
|   | [DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md) | Represents a collection of the properties in a column. |
|   | [DataColumnPropertiesDefaultProperties](T_Spotfire_Dxp_Data_DataColumnProperties_DefaultProperties.md) | Contains predefined name constants for the standard column properties. |
|   | [DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md) | A data column signature is used to identify matching columns in the context of linked data. It contains certain key properties, such as the name, data type, and external id of a previously known column. |
|   | [DataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md) | This is a DataSelection representing a filtering in the DataTables as a subset of the rows. |
|   | [DataFilteringSelectionPropertyNames](T_Spotfire_Dxp_Data_DataFilteringSelection_PropertyNames.md) | Contains property name constants for the public properties of DataFilteringSelection. |
|   | [DataFilteringSelectionCollection](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md) | This a collection of the DataFilteringSelections. This collection can be retrieved from the DataManager. |
|   | [DataFilteringSelectionCollectionPropertyNames](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection_PropertyNames.md) | Contains property name constants for the public properties of DataFilteringSelectionCollection. |
|   | [DataFlow](T_Spotfire_Dxp_Data_DataFlow.md) | Represents a flow of data from the DataSource through an ordered set of DataTransformation's. |
|   | [DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md) | This class is a builder that can be used to dynamically create a DataFlow instance. |
|   | [DataHierarchy](T_Spotfire_Dxp_Data_DataHierarchy.md) | A potentially multilevel index of a data column. |
|   | [DataHistoryBuilder](T_Spotfire_Dxp_Data_DataHistoryBuilder.md) | Represents a builder class to create detail information for the data history. The builder is used to add information to the data history for custom extensions such as DataTransformation, DataSource, Calculation, and so forth. |
|   | [DataLevel](T_Spotfire_Dxp_Data_DataLevel.md) | A single level in a DataHierarchy. |
|   | [DataLevelCollection](T_Spotfire_Dxp_Data_DataLevelCollection.md) | A collection of the levels in a DataHierarchy. |
|   | [DataLoadReport](T_Spotfire_Dxp_Data_DataLoadReport.md) | Captured error messages during load of (typically linked) data. This can be retrieved from the LoadReport. |
|   | [DataLoadReportItem](T_Spotfire_Dxp_Data_DataLoadReport_Item.md) | A categorized message item. |
|   | [DataManager](T_Spotfire_Dxp_Data_DataManager.md) | A DataManager contains the data for an analysis. |
|   | [DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md) | This is a DataSelection representing a marking of rows in the DataTables. |
|   | [DataMarkingSelectionPropertyNames](T_Spotfire_Dxp_Data_DataMarkingSelection_PropertyNames.md) | Contains property name constants for the public properties of DataMarkingSelection. |
|   | [DataMarkingSelectionCollection](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection.md) | This a collection of the DataMarkingSelection objects. This collection can be retrieved from the DataManager. |
|   | [DataMarkingSelectionCollectionPropertyNames](T_Spotfire_Dxp_Data_DataMarkingSelectionCollection_PropertyNames.md) | Contains property name constants for the public properties of DataMarkingSelectionCollection. |
|   | [DataNode](T_Spotfire_Dxp_Data_DataNode.md) | A node in a DataNodeCollection. |
|   | [DataNodeCollection](T_Spotfire_Dxp_Data_DataNodeCollection.md) | A collection of nodes in a hierarchy level. |
|   | [DataProperty](T_Spotfire_Dxp_Data_DataProperty.md) | Definition of a data property. |
|   | [DataPropertyPropertyNames](T_Spotfire_Dxp_Data_DataProperty_PropertyNames.md) | Contains property name constants for the public properties of DataProperty. |
|   | [DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md) | The DataProperty registry is part of the DataManager and contains the properties that can be defined in the analysis. All properties (metadata) that are set must be defined in this registry. |
|   | [DataPropertyRegistryPropertyNames](T_Spotfire_Dxp_Data_DataPropertyRegistry_PropertyNames.md) | Contains property name constants for the public properties of DataPropertyRegistry. |
|   | [DataReader](T_Spotfire_Dxp_Data_DataReader.md) | Obsolete.Provides reading of a forward-only stream of data rows. |
|   | [DataRelation](T_Spotfire_Dxp_Data_DataRelation.md) | This class describes a relation between two DataTables. The relations are contained in a DataRelationCollection, use the Add(DataTable, DataTable, String) method to add new relations. |
|   | [DataRelationPropertyNames](T_Spotfire_Dxp_Data_DataRelation_PropertyNames.md) | Contains property name constants for the public properties of DataRelation. |
|   | [DataRelationCollection](T_Spotfire_Dxp_Data_DataRelationCollection.md) | A collection of DataRelation objects. |
|   | [DataRelationCollectionPropertyNames](T_Spotfire_Dxp_Data_DataRelationCollection_PropertyNames.md) | Contains property name constants for the public properties of DataRelationCollection. |
|   | [DataRow](T_Spotfire_Dxp_Data_DataRow.md) | Flyweight row class used for iterating over a data table. |
|   | [DataRowCursor](T_Spotfire_Dxp_Data_DataRowCursor.md) | Class for sequential scanning through the rows of a data set defined by a collection of columns. |
|   | [DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md) | Represents a resettable iterator of rows values. It is used to retrieve data from a DataSource or DataTransformation. |
|   | [DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md) | Represents a column returned by a DataRowReader. |
|   | [DataRowReaderColumnCollection](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md) | Represents a collection of the DataRowReaderColumns that a DataRowReader returns. |
|   | [DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md) | Container for data-related save settings. This class is set on the DataManager class and defines how the data should be stored when saving the document. |
|   | [DataSelection](T_Spotfire_Dxp_Data_DataSelection.md) | This is the base class for all selections. A selection is an object that defines a subset of rows as a RowSelection for all data tables in the document. See the DataMarkingSelection and DataFilteringSelection for concrete classes. |
|   | [DataSelectionPropertyNames](T_Spotfire_Dxp_Data_DataSelection_PropertyNames.md) | Contains property name constants for the public properties of DataSelection. |
|   | [DataSource](T_Spotfire_Dxp_Data_DataSource.md) | Abstract class for data sources. Used when loading and saving linked data. |
|   | [DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md) | Represents an open connection to a data source. |
|   | [DataTable](T_Spotfire_Dxp_Data_DataTable.md) | A DataTable is a collection of columns and metadata. |
|   | [DataTablePropertyNames](T_Spotfire_Dxp_Data_DataTable_PropertyNames.md) | Contains property name constants for the public properties of DataTable. |
|   | [DataTableCollection](T_Spotfire_Dxp_Data_DataTableCollection.md) | A collection of DataTable objects. The collection of data tables exists in the DataManager. |
|   | [DataTableCollectionPropertyNames](T_Spotfire_Dxp_Data_DataTableCollection_PropertyNames.md) | Contains property name constants for the public properties of DataTableCollection. |
|   | [DataTableProperties](T_Spotfire_Dxp_Data_DataTableProperties.md) | The collection of the properties (metadata) of a DataTable. |
|   | [DataTableSaveSettings](T_Spotfire_Dxp_Data_DataTableSaveSettings.md) | Save settings for a data table. This can be added or retrieved from the DataTableSettings list. |
|   | [DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md) | Represents a transformation of data, when data is imported from a DataSource it may optionally be transformed by one or more transformations. A transformation takes a DataRowReader as input and a DataRowReader as output with the transformed rows. |
|   | [DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md) | Represents a connected DataTransformation. The connection is created when the transformation is bound to a DataRowReader that is used as input to the transformation. |
|   | [DataType](T_Spotfire_Dxp_Data_DataType.md) | This class contains information about a Spotfire data type and the properties of that data type. This is an enumeration class with one static instance for each of the supported data types. |
|   | [DataValue](T_Spotfire_Dxp_Data_DataValue.md) | An abstract base class for flyweight data value containers. More precisely, a DataValue instance contains a value of a particular DataType, and thus every DataValue has a corresponding DataType. (This is not necessarily true for the methods marked Obsolete in this class.) Instances of the generic subclass are normally used, often explicitly, and this non-generic base class is provided only for convenience in contexts where the generic type is not known, or variable. Note that this class is intended as a flyweight, that is, as a reusable container. This means that it is not optimized for memory and is unsuitable for representing arrays or matrices of data values, where a separate DataValue instance is used for each cell. Consider using a more compact representation of the values for such purposes. The DataValue class is not serializable and should not be used for persistent storage. |
|   | [DataValueT](T_Spotfire_Dxp_Data_DataValue_1.md) | Generic flyweight data value container. |
|   | [DataValueCollection](T_Spotfire_Dxp_Data_DataValueCollection.md) | A collection of the row values in a IDataColumn. |
|   | [DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md) | Non-generic cursor class for efficient enumeration of data values. |
|   | [DataValueCursorT](T_Spotfire_Dxp_Data_DataValueCursor_1.md) | Generic cursor class for efficient enumeration of data values. |
|   | [DataValueProperties](T_Spotfire_Dxp_Data_DataValueProperties.md) | A class holding properties for a data value. |
|   | [DataValueTuple](T_Spotfire_Dxp_Data_DataValueTuple.md) | Represents a collection of data values that serves as input to produce a result value. |
|   | [DataView](T_Spotfire_Dxp_Data_DataView.md) | A DataView is a derived view which values are derived from a DataTable. It cannot be added to the DataTableCollection. A DataView cannot be serialized to the document. |
|   | [DataViewPropertyNames](T_Spotfire_Dxp_Data_DataView_PropertyNames.md) | Contains property name constants for the public properties of DataView. |
|   | [DisplayValueSettings](T_Spotfire_Dxp_Data_DisplayValueSettings.md) | Settings for how to display data column values in filters and categorical axes. |
|   | [DisplayValueSettingsPropertyNames](T_Spotfire_Dxp_Data_DisplayValueSettings_PropertyNames.md) | Property names for the DisplayValueSettings document node. |
|   | [DistinctDataValue](T_Spotfire_Dxp_Data_DistinctDataValue.md) | A wrapper class that holds a value that can occur in the column of a data table. The class provides equality and an ordering of the values even if they are of different underlying types. Values of the class can therefore be used in UndoableList and UndoableDictionary. |
|   | [HierarchyColumn](T_Spotfire_Dxp_Data_HierarchyColumn.md) | An instance of this class can be retrieved from a DataColumn using the AsT method when the column type of the DataColumn is Hierarchy. This class is used for modifying the hierarchy column. |
|   | [HierarchyDefinition](T_Spotfire_Dxp_Data_HierarchyDefinition.md) | This is a definition of a hierarchy. |
|   | [HighlightSelection](T_Spotfire_Dxp_Data_HighlightSelection.md) | This is a highlight selection, it changes when the user moves the mouse cursor over the plots. A highlight selection is a special kind of selection which should only be used from user interface code and the events from this selection can only be received by external event handlers. |
|   | [HighlightSelectionPropertyNames](T_Spotfire_Dxp_Data_HighlightSelection_PropertyNames.md) | Contains property name constants for the public properties of DataFilteringSelection. |
|   | [IndexSet](T_Spotfire_Dxp_Data_IndexSet.md) | A bitset-like class that represents a collection of indices, typically a subset of the rows in a IDataColumn or similar. |
|   | [MutableValueCursorT](T_Spotfire_Dxp_Data_MutableValueCursor_1.md) | A generic mutable cursor class that should be used when reading data from a DataRowReader. |
|   | [NameString](T_Spotfire_Dxp_Data_NameString.md) | Provides static utility methods for validating and creating strings representing names. These methods should be used when creating names for elements in the data manager, like a data table or a data column. |
|   | [NodeToRowIndexMap](T_Spotfire_Dxp_Data_NodeToRowIndexMap.md) | A mapping between the rows in the column/table and the nodes in a hierarchy level. |
|   | [PartialDataLoadReport](T_Spotfire_Dxp_Data_PartialDataLoadReport.md) | Represents a report containing error messages from a data loading phase. |
|   | [PersistentDataView](T_Spotfire_Dxp_Data_PersistentDataView.md) | This is a wrapper class around a DataView which performs the code for serializing the DataView since a data view is not possible to persist. |
|   | [PersistentDataViewPropertyNames](T_Spotfire_Dxp_Data_PersistentDataView_PropertyNames.md) | Contains property name constants for the public properties of PersistentDataView. |
|   | [ResultColumn](T_Spotfire_Dxp_Data_ResultColumn.md) | An instance of this class can be retrieved from a DataColumn using the AsT method when the column type of the DataColumn is Result. This class is used for modifying the result column. |
|   | [ResultProperties](T_Spotfire_Dxp_Data_ResultProperties.md) | Represents the metadata about the result from a data source, transformation or calculation. These properties are used to set properties on the resulting data table. |
|   | [RowSelection](T_Spotfire_Dxp_Data_RowSelection.md) | This is a representation of a selection of rows in a table. It is currently created from an enumeration of row indexes or IndexSet but may be extended in the future to support symbolic marking. |
|   | [SourceView](T_Spotfire_Dxp_Data_SourceView.md) | This class describes operations performed on a DataTable. The SourceView consists of DataOperations and the columns returned by AdditionalDataColumns. |
|   | [TagsColumn](T_Spotfire_Dxp_Data_TagsColumn.md) | An instance of this class can be retrieved from a DataColumn using the AsT method when the column type of the DataColumn is Tags. This class is used for modifying the tags column. |

## Structures

---

|   | Structure | Description |
| --- | --- | --- |
|   | [Range](T_Spotfire_Dxp_Data_Range.md) | A Range represents a double-precision floating-point interval. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md) | This is the interface for reading data from a column. You should not implement this interface. Use the ColumnBuilderT class to create columns. |
|   | [IDataNodeProducer](T_Spotfire_Dxp_Data_IDataNodeProducer.md) | This is the interface for creating data nodes. |
|   | [IDataValueProducer](T_Spotfire_Dxp_Data_IDataValueProducer.md) | Obsolete.Producer interface for data values, used with enumerators. |
|   | [IValidator](T_Spotfire_Dxp_Data_IValidator.md) | Obsolete.Validates an item of a specific DataType. |
|   | [IValidatorT](T_Spotfire_Dxp_Data_IValidator_1.md) | Obsolete.Validates an item of the specified type. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [DataTransformationConnectionTransformationExecutor](T_Spotfire_Dxp_Data_DataTransformationConnection_TransformationExecutor.md) | A delegate for executing a transformation and returning a DataRowReader. |
|   | [DataValueTransformS, T](T_Spotfire_Dxp_Data_DataValueTransform_2.md) | Generic data value transform. |
|   | [QueryExecutor](T_Spotfire_Dxp_Data_QueryExecutor.md) | Obsolete.A delegate for executing query and returning a DataReader. |
|   | [QueryExecutor2](T_Spotfire_Dxp_Data_QueryExecutor2.md) | A delegate for executing query and returning a DataRowReader. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [CalculationExecutionPromptMode](T_Spotfire_Dxp_Data_CalculationExecutionPromptMode.md) | Specifies prompt modes for calculation executions. |
|   | [CalculationUpdateBehavior](T_Spotfire_Dxp_Data_CalculationUpdateBehavior.md) | Specifies the update behavior for calculations. |
|   | [DataColumnType](T_Spotfire_Dxp_Data_DataColumnType.md) | Enum for IDataColumn categories. The DataColumnType for an IDataColumn can be retrieved from the ColumnType property. |
|   | [DataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md) | Attributes for a DataProperty. Custom data properties should almost always use DefaultAttributes. |
|   | [DataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md) | The different classes that a DataProperty can belong to. |
|   | [DataSelectionCombinationMethod](T_Spotfire_Dxp_Data_DataSelectionCombinationMethod.md) | Defines how to combine data selections. |
|   | [DataSelectionOperation](T_Spotfire_Dxp_Data_DataSelectionOperation.md) | Enum for data selection operations. |
|   | [DataSelectionResetBehavior](T_Spotfire_Dxp_Data_DataSelectionResetBehavior.md) | Obsolete.Specifies the reset behavior of a DataSelection. This setting specifies what the value of a selection should be by default. |
|   | [DataSelectionScope](T_Spotfire_Dxp_Data_DataSelectionScope.md) | Obsolete.Specifies the scope of a DataSelection. Determines which tables are affected by a setting a selection. |
|   | [DataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md) | Defines how a DataSource should prompt a user for settings when loading data. |
|   | [DisplayValueSortMode](T_Spotfire_Dxp_Data_DisplayValueSortMode.md) | Defines how display values in a data column are sorted in filters and categorical axes. |
|   | [HierarchyNestingMode](T_Spotfire_Dxp_Data_HierarchyNestingMode.md) | Determines how each level in the Hierarchy should relate to the next level. |
|   | [JoinType](T_Spotfire_Dxp_Data_JoinType.md) | Describes which join type that should be used when joining two tables into a new table. This is used in the AddColumnsSettings class to specify how the join should be performed. |
|   | [LimitingMarkingsEmptyBehavior](T_Spotfire_Dxp_Data_LimitingMarkingsEmptyBehavior.md) | Defines alternatives for visualization of empty data selections. |
|   | [RelatedRowsPropagation](T_Spotfire_Dxp_Data_RelatedRowsPropagation.md) | The behavior for propagation of filter selections between related tables. This is used in DataFilteringSelection. |
|   | [SortOrder](T_Spotfire_Dxp_Data_SortOrder.md) | Defines the order for a sort operation. |
