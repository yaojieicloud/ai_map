# Spotfire.Dxp.Application.Calculations Namespace

| Spotfire.Dxp.Application.Calculations Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Calculationsnamespace contains classes used by data calculations.
More specific functionality is provided in the Spotfire.Dxp.Application.Calculations.DataRelationships namespace.

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [CalculationTSettings, TResults](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md) | Base class for calculations. |
|   | [CalculationTSettings, TResultsPropertyNames](T_Spotfire_Dxp_Application_Calculations_Calculation_2_PropertyNames.md) | Contains property name constants for the public properties of CalculationTSettings, TResults. |
|   | [CalculationCollection](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md) | A collection of calculation instances. |
|   | [CalculationCollectionPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationCollection_PropertyNames.md) | Contains property name constants for the public properties of CalculationCollection. |
|   | [CalculationDependency](T_Spotfire_Dxp_Application_Calculations_CalculationDependency.md) | Abstract base class for a single dependency for a calculation. |
|   | [CalculationDependencyPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationDependency_PropertyNames.md) | Contains property name constants for the public properties of CalculationDependency. |
|   | [CalculationDependencyT](T_Spotfire_Dxp_Application_Calculations_CalculationDependency_1.md) | Abstract base class for typed CalculationDependency |
|   | [CalculationDependencyTPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationDependency_1_PropertyNames.md) | Contains property name constants for the public properties of CalculationDependencyT. |
|   | [CalculationDependencyCollection](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyCollection.md) | Abstract base class for dependencies for a calculation. |
|   | [CalculationDependencyCollectionPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyCollection_PropertyNames.md) | Contains property name constants for the public properties of CalculationDependencyCollection. |
|   | [CalculationDependencyCollectionT](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyCollection_1.md) | Abstract typed base class for dependencies for a calculation. |
|   | [CalculationDependencyCollectionTPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyCollection_1_PropertyNames.md) | Contains property name constants for the public properties of CalculationDependencyCollectionT. |
|   | [CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md) | Used to uniquely identify a dependency of a calculation. |
|   | [CalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md) | Abstract base class for CalculationFactories. |
|   | [CalculationFactoryTCalculation](T_Spotfire_Dxp_Application_Calculations_CalculationFactory_1.md) | Abstract typed base class for CalculationFactories. |
|   | [CalculationResults](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md) | Abstract base class for calculation results. After a calculation has been executed the results can be found here. This class must be extended to implement a specialized results class that is suited for a concrete calculations implementation. |
|   | [CalculationResultsCalculationResultsIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers.md) | Implement this to contain CalculationResultsIdentifier objects to uniquely identify each result in this CalculationResults. |
|   | [CalculationResultsPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationResults_PropertyNames.md) | Contains property name constants for the public properties of CalculationResults. |
|   | [CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md) | Used to uniquely identify a result in CalculationResults. |
|   | [CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md) | Base class for calculation settings. Holds the input to a calculation and uses it to determine when the calculation needs to be rerun, invalidated etc. This class must be extended to implement a specialized settings class that is suited for a concrete calculations implementation. |
|   | [CalculationSettingsCalculationDependencyIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md) | Implement this to contain CalculationDependencyIdentifier objects to uniquely identify each result in this CalculationSettings. |
|   | [CalculationSettingsPropertyNames](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_PropertyNames.md) | Contains property name constants for the public properties of CalculationSettings. |
|   | [CalculationSettingsValidationResult](T_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult.md) | Report from the CalculationSettings validation. Contains any errors or warnings that this resulted in. These can then be displayed to the user or added to if the implementation wants to do additional checks. |
|   | [CalculationTypeIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationTypeIdentifiers.md) | Defines the type identifiers for built-in calculations |
|   | [ColumnsCalculationResult](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult.md) | Keeps references to columns resulting from a calculation and corresponding to a particular CalculationResultsIdentifier. |
|   | [ColumnsCalculationResultPropertyNames](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult_PropertyNames.md) | Contains property name constants for the public properties of ColumnsCalculationResult. |
|   | [DataColumnCalculationDependency](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependency.md) | A calculation dependency on a single column. |
|   | [DataColumnCalculationDependencyPropertyNames](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependency_PropertyNames.md) | Contains property name constants for the public properties of DataColumnCalculationDependency. |
|   | [DataColumnCalculationDependencyCollection](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md) | A calculation dependency on a group of columns. |
|   | [DataColumnCalculationDependencyCollectionPropertyNames](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection_PropertyNames.md) | Contains property name constants for the public properties of DataColumnCalculationDependencyCollection. |
|   | [DataSelectionCalculationDependency](T_Spotfire_Dxp_Application_Calculations_DataSelectionCalculationDependency.md) | Represents a calculation dependency on a DataSelection |
|   | [DataSelectionCalculationDependencyPropertyNames](T_Spotfire_Dxp_Application_Calculations_DataSelectionCalculationDependency_PropertyNames.md) | Contains property name constants for the public properties of DataSelectionCalculationDependency. |
|   | [ResultAccumulator](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md) | Accumulator used to add the results of a calculation. |
