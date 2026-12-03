# ReferenceLayer Class

| ReferenceLayer Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a layer of reference elements.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.LayersLayer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)Spotfire.Dxp.Application.Visuals.ReferenceElementsReferenceLayerNamespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(71, 0)] public sealed class ReferenceLayer : Layer
```

The ReferenceLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Band](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Band.md) | Gets the band reference element settings. |
|   | [BarSegmentHandling](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_BarSegmentHandling.md) | Gets or sets a value specifying how reference elements are rendered on a BarChart or CombinationChart for different values of StackMode. |
|   | [Box](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Box.md) | Gets the box reference element settings. |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ColorAxis.md) | Gets the color axis of this ReferenceLayer. This axis can be used to define a color assignments for reference elements that differs from that of the parent visualization. |
|   | [ColumnNameMatchTarget](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ColumnNameMatchTarget.md) | Gets or sets a value that override the standard column name matching behavior to instead match on columns from this target axis. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Data.md) | Gets the reference layer data. |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Details.md) | Gets the details object for this layer, containing items that control tooltip settings. |
|   | [DisplayName](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_DisplayName.md) | Gets the display name.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [ElementByAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ElementByAxis.md) | Gets the element-by axis of this ReferenceLayer. This axis is used to perform additional grouping of reference elements. The expression set on this axis must be categorical. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_Enabled.md) | Gets or sets a value indicating whether this layer is enabled.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [EvaluationModes](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_EvaluationModes.md) | Gets or sets the evaluation modes, describing which axes to group by. The grouping expressions used on the X, Color and Trellis axes are defined by the corresponding axis in the parent visualization. However, the X and Color expressions can be overridden by the XAxis and ColorAxis owned by a ReferenceLayer instance. Additional grouping can be achieved by using the ElementByAxis which is unrelated to the evaluation modes. |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Expression.md) | Gets or sets the expression. This is a shorthand to access the Expression of ValueColumn. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsBackground](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_IsBackground.md) | Gets or sets a value indicating whether to render this element in the background. That is, behind the data layer. |
|   | [Label](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Label.md) | Gets the label reference element settings. |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Legend.md) | Gets the legend object for this layer. |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_LegendItem.md) | Gets the legend item object for this layer. |
|   | [LegendTitleItem](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_LegendTitleItem.md) | Gets the legend item object for the title of this layer. |
|   | [LimitByMarking](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_LimitByMarking.md) | Gets or sets a value indicating whether to limit the reference layer to the marked data. |
|   | [Line](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Line.md) | Gets the line reference element settings. |
|   | [LineConnection](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_LineConnection.md) | Gets the line connection reference element settings. |
|   | [Marker](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Marker.md) | Gets the marker reference element settings. |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_Name.md) | Gets or sets the name of this Layer instance. If set to a non-empty string, this name is used as the DisplayName of this instance.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [Relations](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Relations.md) | Gets the visualizationRelations. |
|   | [SecondaryExpression](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_SecondaryExpression.md) | Gets or sets the secondary expression. This is a shorthand to access the Expression of SecondaryValueColumn. |
|   | [SecondaryValueColumn](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_SecondaryValueColumn.md) | Gets the secondary value column. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Transparency.md) | Gets or sets a value for the relative transparency. This value is always in the range [0, 1], where 0 is fully opaque and 1 is fully transparent. |
|   | [ValueAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ValueAxis.md) | Gets or sets a value indicating which axis in the parent visualization that is the value axis. |
|   | [ValueColumn](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ValueColumn.md) | Gets the value column. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_Width.md) | Gets or sets a value for the relative width. This value is always in the range [0, 100], where 100 is the full width of the categorical element and 0 means that the element is not visible. |
|   | [XAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_XAxis.md) | Gets the "X axis" of this ReferenceLayer. This axis can be used to override the expression of the parent category axis, when it is continuous. The expression set on this overriding axis must be continuous and have a type that matches that of the parent category axis. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [MoveTo](M_Spotfire_Dxp_Application_Visuals_Layers_Layer_MoveTo.md) | Moves this instance to the specified targetCollection. This Layer is removed from the LayerCollection where is currently resides and placed last in the targetCollection.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)